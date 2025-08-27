from dataclasses import Field
import time
import sys
from atomic_agents import BaseTool, BaseToolConfig, BaseIOSchema
from typing import List
from tempfile import TemporaryDirectory


# Input Schemas
class LSToolInput(BaseIOSchema):
    """
    Input schema for the ls tool.
    """
    path: str = Field(..., description="The path to run ls on.")


class ReadFileToolInput(BaseIOSchema):
    """
    Input schema for the read file tool.
    """
    file_path: str = Field(..., description="The path to the file to read.")


class ChangeDirectoryToolInput(BaseIOSchema):
    """
    Input schema for the change directory tool.
    """
    path: str = Field(..., description="The path to change directory to.")


class CreateAndMoveToTempDirectoryToolInput(BaseIOSchema):
    """
    Input schema for the create and move to temp directory tool.
    """
    pass


class RunShellCommandToolInput(BaseIOSchema):
    """
    Input schema for the run shell command tool.
    """
    command: str = Field(..., description="The command to run.")


# Output Schemas
class LSToolOutput(BaseIOSchema):
    """
    Output schema for the ls tool.
    """
    output: List[str] = Field(..., description="The output of the ls command.")


class ChangeDirectoryToolOutput(BaseIOSchema):
    """
    Output schema for the change directory tool.
    """
    success: bool = Field(..., description="Whether the cd command was successful.")
    output: str = Field(..., description="The output of the cd command.")


class CreateAndMoveToTempDirectoryToolOutput(BaseIOSchema):
    """
    Output schema for the create and move to temp directory tool.
    """
    success: bool = Field(..., description="Whether the cd command was successful.")
    output: str = Field(..., description="The output of the cd command.")


class RunShellCommandToolOutput(BaseIOSchema):
    """
    Output schema for the run shell command tool.
    """
    success: bool = Field(..., description="Whether the shell command was successful.")
    output: str = Field(..., description="The output of the shell command.")


# Tool Definitions
class LSTool(BaseTool[LSToolInput, LSToolOutput]):
    """
    Tool for running ls.
    """
    input_schema = LSToolInput
    output_schema = LSToolOutput

    def __init__(self, config: BaseToolConfig):
        super().__init__(config)

    def run(self, input: LSToolInput) -> LSToolOutput:
        return LSToolOutput(output=self.run_ls(input.path))

    def run_ls(self, path: str):
        print(f"Agent wants to run ls on {path}")
        ans = input("Y/N: ")
        if (ans != "Y"):
            return "User denied permission to run ls"
        print("Running ls...")
        time.sleep(1)
        command = f"ls {path}"
        output = sys.subprocess.run(command, shell=True, capture_output=True, text=True)
        return f"ls output: {output}"


class ChangeDirectoryTool(BaseTool[ChangeDirectoryToolInput, ChangeDirectoryToolOutput]):
    """
    Tool for changing directory.
    """
    input_schema = ChangeDirectoryToolInput
    output_schema = ChangeDirectoryToolOutput

    def run(self, input: ChangeDirectoryToolInput) -> ChangeDirectoryToolOutput:
        return ChangeDirectoryToolOutput(success=self.run_cd(input.path))

    def run_cd(self, path: str):
        return self.change_directory(path)

    def change_directory(self, path: str):
        print(f"Agent wants to change directory to {path}")
        ans = input("Y/N: ")
        if (ans != "Y"):
            return "User denied permission to change directory"
        print("Changing directory...")
        time.sleep(1)
        command = f"cd {path}"
        output = sys.subprocess.run(command, shell=True, capture_output=True, text=True)
        success = None
        if (output.returncode == 0):
            success = True
        else:
            success = False
        return ChangeDirectoryToolOutput(success=success, output=f"cd output: {output}")


class CreateAndMoveToTempDirectoryTool(BaseTool[CreateAndMoveToTempDirectoryToolInput, CreateAndMoveToTempDirectoryToolOutput]):
    """
    Tool for creating and moving to a temp directory.
    """
    input_schema = CreateAndMoveToTempDirectoryToolInput
    output_schema = CreateAndMoveToTempDirectoryToolOutput

    def run(self, input: CreateAndMoveToTempDirectoryToolInput) -> CreateAndMoveToTempDirectoryToolOutput:
        return CreateAndMoveToTempDirectoryToolOutput(success=self.run_cd(input.path))

    def run_cd(self, path: str):
        return self.create_temp_dir_and_move(path)

    def create_temp_dir_and_move(self):
        print("Agent wants to create a temp directory and move to it")
        ans = input("Y/N: ")
        if (ans != "Y"):
            return "User denied permission to create a temp directory and move to it"
        print("Creating temp directory and moving to it...")
        time.sleep(1)
        with TemporaryDirectory() as temp_dir:
            print(f"Created temp directory: {temp_dir}")
            command = f"cd {temp_dir}"
            output = sys.subprocess.run(command, shell=True, capture_output=True, text=True)
            success = None
            if (output.returncode == 0):
                success = True
            else:
                success = False
            return CreateAndMoveToTempDirectoryToolOutput(success=success, output=f"cd output: {output}")


class RunShellCommandTool(BaseTool[RunShellCommandToolInput, RunShellCommandToolOutput]):
    """
    Tool for running a shell command.
    """
    input_schema = RunShellCommandToolInput
    output_schema = RunShellCommandToolOutput

    def run(self, input: RunShellCommandToolInput) -> RunShellCommandToolOutput:
        return RunShellCommandToolOutput(success=self.run_shell_command(input.command))

    def run_shell_command(self, command: str):
        return self.run_shell_command(command)


    def run_shell_command(self, command: str):
        print(f"Agent wants to run shell command: {command}")
        ans = input("Y/N: ")
        if (ans != "Y"):
            return "User denied permission to run shell command"
        print("Running shell command...")
        time.sleep(1)
        output = sys.subprocess.run(command, shell=True, capture_output=True, text=True)
        success = None
        if (output.returncode == 0):
            success = True
        else:
            success = False
        return RunShellCommandToolOutput(success=success, output=f"shell command output: {output}")


# class ReadFileTool(BaseTool[ReadFileToolInput, ReadFileToolOutput]):


def run_git_status(path: str):
    print(f"Agent wants to run git status on {path}")
    ans = input("Y/N: ")
    if (ans != "Y"):
        return "User denied permission to run git status"
    print("Running ls...")
    time.sleep(1)
    command = "git status"
    output = sys.subprocess.run(command, shell=True, capture_output=True, text=True)
    return f"git status output: {output}"


